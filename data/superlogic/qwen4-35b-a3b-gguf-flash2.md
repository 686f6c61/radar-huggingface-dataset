# SuperLogic/Qwen4-35B-A3B-GGUF-Flash2

## Resumen

Qwen4-35B-A3B-GGUF-Flash2 es una redistribución en formato GGUF del modelo Qwen4-35B-A3B de Qwen, una arquitectura MoE (mixture of experts) de 35.037.607.040 parámetros totales con 3B activos por token y una ventana de contexto anunciada de hasta 307.200 tokens (512K con configuración ampliada). La publica el usuario SuperLogic como mirror del repositorio canónico SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF, y su interés principal no está en los pesos en sí, sino en el empaquetado: una cuantización IQ3_XXS reordenada en un layout "trunk-40" acompañada de un cabezal borrador (draft head) DFlash2 y un perfil de enrutamiento de expertos pensados para el motor Flash2 propietario del autor.

El modelo resuelve un problema concreto de inferencia local: ejecutar un MoE de 35B con contexto muy largo en una GPU de portátil de 8 GB de VRAM. Según la model card, con el motor Flash2 y una batería de flags específicos se alcanzan cifras de 153 tok/s de media (217,7 tok/s de pico a 3 s) en una RTX 4060 Laptop de 8 GB, 110 tok/s en chat, 200 tok/s en ediciones de código sobre contexto ya visto y 111,5 tok/s con 247.855 tokens en contexto.

Es relevante ahora porque demuestra que el cuello de botella de estos MoE no es solo el tamaño de los pesos, sino la gestión de la caché de expertos y del KV cache: la propia model card documenta subidas de tasa de acierto de caché de expertos del 46 % al 82 % solo con ajustes de flags. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4; layout trunk-40 en la variante Flash2 |
| Parametros totales | 35.037.607.040 (35B) |
| Parametros activos | 3B (denominación A3B) |
| Longitud de contexto | 307.200 tokens medidos en el perfil principal; 524.288 con `--max-context 524288` |
| Tipos de cuantizacion | IQ3_XXS (tronco, GSQ-RCO de ISTA-DASLab) e IQ4_NL (tabla de memoria n-gram/PLE en `standard/`); no disponible el resto de variantes |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors también listado en los tags del Hub); repo de 62,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B de parámetros totales y 3B activos por token, lo que reduce el coste de cómputo por paso a cambio de almacenar todos los expertos en memoria o en disco y gestionar su carga dinámica. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La capa añadida por esta publicación es de ingeniería de inferencia, no de entrenamiento. Se reempaqueta el tronco IQ3_XXS en un layout "trunk-40" con packs de expertos que el motor Flash2 carga directamente, se añade un cabezal borrador DFlash2 para decodificación especulativa y un perfil de enrutamiento de expertos para la caché por capa. La model card indica explícitamente que la numerica de la cuantización no cambia: es una release de layout y drafter, no una cuantización nueva. La decodificación especulativa se combina con una cadena de búsqueda (lookup chain) de 16 posiciones, emparejamiento de sufijos de hasta 24 gramos y poda de fallos de bajo fanout. Además, en el directorio `standard/` se distribuyen dos shards GGUF convencionales: el tronco IQ3_XXS original y la tabla de memoria n-gram/PLE cuantizada a IQ4_NL (11,5 GB en lugar de 40,96 GB en BF16).

## Capacidades

- Generación de texto conversacional en inglés y chino, incluido un modo no-thinking citado en las mediciones de rendimiento.
- Edición de código sobre contexto ya procesado, con aceleración de hasta 2,18x frente a una generación desde cero según la model card.
- Decodificación especulativa mediante el borrador DFlash2 y emparejamiento de sufijos para reutilizar tramos previos del contexto.
- Ventana de contexto muy larga: 307.200 tokens de serie y 524.288 configurables, con K/V en fp16 y caché parcial en VRAM más RAM fijada (pinned).
- Inferencia local en GPU de consumo: perfil validado en una RTX 4060 Laptop de 8.188 MiB.
- API compatible con OpenAI a través del motor Flash2, con release para Windows.
- Capacidad de tool calling, uso de agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en portátil con 8 GB de VRAM: con el perfil de contexto de 300K y el drafter de sufijos, el modelo edita ficheros que ya están en contexto a 200 tok/s, útil para refactorizaciones sobre repositorios medianos sin nube.
- Edición de documentos largos: la ventana de 247.855 tokens viva permite cargar un manual o un repositorio documental completo y hacer preguntas o reescrituras sin trocear ni perder referencias cruzadas.
- Autocompletado y edición asistida en IDE: la ventana corta de verificación (16 en lugar de 64) y el emparejamiento de 24 gramos reducen la latencia en regiones de código repetitivo, que es el patrón típico de copiar-pegar y renombrar.
- Prototipado offline en entornos sin conexión: los dos shards `standard/` son GGUF convencionales y cargan en llama.cpp o cualquier runtime con soporte de Qwen4, por lo que sirven para pruebas funcionales en máquinas sin el motor propietario.
- Servicio de chat multilingüe inglés-chino en infraestructura propia: con la API compatible con OpenAI del motor Flash2 se puede montar un endpoint local con 110 tok/s en una GPU de consumo.
- Análisis de trazas o ficheros de registro muy extensos: el prefill alcanza 1.300+ tok/s en prompts cortos y 650 tok/s con un prompt de 247K tokens, lo que hace viable introducir grandes volúmenes de texto por consulta.
- Demo educativa de decodificación especulativa: los flags y sus efectos medidos (win-max-t, lookup-max-t, caché de expertos por capa, reserva de VRAM) están documentados uno a uno y se pueden reproducir para estudiar el impacto de cada parámetro.

## Benchmarks y rendimiento

Las cifras publicadas por el autor son mediciones de velocidad de inferencia, no benchmarks de calidad (no hay MMLU, HumanEval ni GSM8K en la información disponible).

| Metrica | Valor | Condiciones |
|---|---|---|
| Prefill | 1.300+ tok/s | Prompts cortos |
| Prefill en contexto largo | 650 tok/s | Prompt de 247K tokens |
| Media general | 153,1 tok/s | RTX 4060 Laptop 8 GB, modo no-thinking, sesión real |
| Pico a 3 segundos | 217,7 tok/s | Misma configuración |
| Chat / prosa | 110 tok/s | 2.529 tokens en 27 s |
| Edición de código | 200 tok/s | Edición real de HTML de 259 líneas, 2,18x sobre generación limpia |
| Contexto 300K | 111,5 tok/s estables | 247.855 tokens vivos (80 % de 307.200) |
| Tasa de acierto de caché de expertos | 94,8 % | Perfil de 153 tok/s |
| Tasa de acierto de caché de expertos | 71,6 % | Perfil de 300K a 111,5 tok/s |
| Acierto de caché, antes/después | 46 % → 82 % | Con `--expert-cache-per-layer` |
| Int8 K/V frente a fp16 K/V | 37,5 frente a 91,8 tok/s | Int8 es 2x más lento |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM: el perfil validado usa una GPU de 8.188 MiB con 4.096 celdas de KV en VRAM y 2,5 GiB en RAM fijada; con el flag `--vram-reserve-mib 900` se dejan unos 900 MiB libres para evitar paginación de WDDM.
- RAM del sistema: 12 GiB reservados para expertos (`--ram-experts-gb 12`), de los cuales 11,3 GiB quedan cubiertos y eliminan las lecturas de fichero por petición; la máquina de referencia lleva 32 GB DDR5.
- GPU recomendadas: RTX 4060 Laptop 8 GB es la referencia medida. No hay datos publicados sobre A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, con 8 GB de VRAM según las mediciones del autor, siempre que se use el perfil de flags completo.
- Opciones de despliegue: motor Flash2 (release para Windows, API compatible con OpenAI) para las cifras publicadas; los shards de `standard/` cargan en llama.cpp o cualquier runtime con soporte de Qwen4, pero «a velocidad ordinaria» según el propio autor. Ollama y TGI no se mencionan en la información disponible.
- Almacenamiento: el repositorio ocupa 62,4 GB; el tronco IQ3_XXS más la tabla IQ4_NL en `standard/` requieren 11,5 GB para la tabla en lugar de los 40,96 GB de la versión BF16.
- Latencia y throughput: ver la tabla de benchmarks; el prefill de 247K tokens se sitúa en 650 tok/s y el decode en 111,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF-Flash2 | 35B totales, 3B activos | 307.200 (524.288 configurable) | 153 tok/s medio en RTX 4060 Laptop 8 GB; 200 tok/s en ediciones de código | Apache 2.0 | Hugging Face (GGUF) + motor Flash2 en GitHub |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible en la información | No disponible | No disponible en la información | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, 3B activos | No disponible | No disponible | No disponible en la información | Hugging Face (cuantización IQ3_XXS de origen) |
| SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF | 35B totales, 3B activos | 307.200 | Mismas cifras (repositorio canónico) | Apache 2.0 | Hugging Face |

El resto de alternativas de la misma categoría (otros MoE de ~30-35B con 3B activos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las velocidades publicadas dependen del motor Flash2 y de un conjunto concreto de flags; en llama.cpp, Ollama o cualquier runtime GGUF genérico el rendimiento es «ordinario» según el propio autor.
- Los ficheros de la raíz (`trunk40`, `packs/`, `dflash2/`, `expert-profile`) no son intercambiables con los shards de `standard/`.
- La cuantización IQ3_XXS es agresiva; no hay datos publicados de degradación de calidad frente al modelo en BF16.
- Idiomas declarados únicamente inglés y chino; el rendimiento en castellano no está documentado.
- Solo se documenta como base el modelo Qwen4-35B-A3B; composición del dataset y proceso de alineación no disponibles, por lo que no se pueden evaluar sesgos conocidos.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad; en contextos de 247.855 tokens el autor muestra una salida de ejemplo, pero no una batería de pruebas.
- La licencia Apache 2.0 figura en los metadatos del repositorio, aunque la model card no detalla condiciones adicionales del motor Flash2, que es software separado en GitHub.
- `--kv-grow` está desactivado en Windows por falta de VMM, lo que limita el crecimiento dinámico de KV en esa plataforma.
- El repositorio se declara mirror de otro; conviene verificar cuál es la versión mantenida antes de fijar una dependencia en producción.
- K/V en int8 duplica la lentitud del decode (37,5 frente a 91,8 tok/s), por lo que no es una vía razonable para ahorrar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-GGUF-Flash2
- Repositorio canónico en Hugging Face: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF
- Cuantización de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Flash2 (GitHub): https://github.com/zgsndzq/qwen4-35b-flash2
- Captura de rendimiento no-thinking: https://raw.githubusercontent.com/zgsndzq/qwen4-35b-flash2/main/docs/copydrafter/nonthink-153toks-peak218.png
