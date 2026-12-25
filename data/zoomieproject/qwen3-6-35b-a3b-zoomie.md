# ZoomieProject/Qwen3.6-35B-A3B-Zoomie

## Resumen
ZoomieProject/Qwen3.6-35B-A3B-Zoomie es una release de pesos cuantizados y empaquetados del modelo Qwen/Qwen3.6-35B-A3B, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de 35B de parametros totales con 3B activos por token (segun la nomenclatura del modelo base). El autor, ZoomieProject, no es el desarrollador original: distribuye packs de pesos en un formato propio de Zoomie, consumibles por el runtime homonimo (dillon-blake/Zoomie), derivados del checkpoint `345d467b117d1fd5eda9b879a5988de9ae5f47a7`. El problema que resuelve es el de la inferencia local y de bajo coste: los packs NVFP4 de 20,09 GiB y NVFP4-Compact de 17,33 GiB reducen el peso de un modelo de 35B a un tamano desplegable en GPU de 24 GB, con un drafter de decodificacion especulativa (DFlash 2, 0,46 GiB).

La relevancia actual es de infraestructura de despliegue, no de calidad del modelo: se publica bajo licencia Apache-2.0, con 0 descargas y 0 likes en el momento de la consulta, y con un repositorio de 40,7 GB que contiene varias variantes y el drafter. La informacion disponible describe el empaquetado, no los datos de entrenamiento del modelo base, ni los idiomas soportados, ni benchmarks.

No hay pipeline declarado en la ficha de Hugging Face; la inferencia depende del runtime Zoomie, que no es ninguno de los framework habituales (vLLM, TGI, llama.cpp, Ollama). Esto implica un riesgo de adopcion: el modelo no es cargable como safetensors estandar, aunque el tag listado por la plataforma sea `safetensors` y `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), segun la nomenclatura y el checkpoint del base model Qwen/Qwen3.6-35B-A3B; el detalle interno no esta en la informacion disponible |
| Parametros totales | 35B (segun el ID del modelo base); no disponible como dato verificado en la model card |
| Parametros activos | 3B (segun el ID del modelo base); no disponible como dato verificado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pack de 20,09 GiB) y NVFP4-Compact (pack de 17,33 GiB); tag `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario de Zoomie (`model.zoomie`, `drafter.zoomie`), con `build.toml` y receta por variante; no se distribuyen safetensors cargables directamente |

Tabla adicional de variantes publicadas:

| Carpeta | Variante | Tamano del pack |
|---|---|---|
| `nvfp4/` | NVFP4 | 20,09 GiB |
| `nvfp4-compact/` | NVFP4-Compact | 17,33 GiB |
| `dflash2/` | Drafter DFlash 2 (decodificacion especulativa) | 0,46 GiB |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada, mas alla de lo que sugiere su nomenclatura (MoE de 35B totales y 3B activos) y de que el modelo de referencia es Qwen/Qwen3.6-35B-A3B. Tampoco se dispone del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica que si documenta el autor esta en el nivel de distribucion y ejecucion. El repositorio organiza los pesos en "weight packs": un unico fichero `model.zoomie` por variante, acompanado del checkpoint de origen registrado sin pesos, la receta de cuantizacion y un `build.toml` que permite reconstruir el build indicando `[model] pack` con la ruta de la carpeta. La cuantizacion emplea NVFP4 (formato de 4 bits con bloque de escala de tipo FP8/FP4, en la linea de los formatos NVFP4 de NVIDIA) en dos densidades: una version estandar y una version Compact con un pack ~14% menor (17,33 GiB frente a 20,09 GiB).

Sobre la decodificacion especulativa, el autor describe un drafter que propone varios tokens a la vez para que el modelo los verifique, con el objetivo de acelerar el build. Se publica el drafter DFlash 2 como pack independiente de 0,46 GiB, reutilizable con cualquiera de las dos variantes de pesos.

## Capacidades
- Generacion de texto autoregresiva; la calidad y el alcance exactos estan definidos por el modelo base Qwen3.6-35B-A3B, cuyos detalles no se documentan en esta release.
- Inferencia con cuantizacion NVFP4 de 4 bits, en dos variantes de tamano de pack.
- Decodificacion especulativa mediante el drafter DFlash 2 (0,46 GiB), que acelera la generacion al verificar varios tokens propuestos por paso.
- Carga y construccion reproducibles mediante `build.toml` y recetas por variante.
- Soporte de tool calling, capacidades de agente, razonamiento, codigo, vision, audio o modo de pensamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas de la ficha de Hugging Face figura como no disponible.

## Casos de uso
- Despliegue local en GPU de 24 GB: el pack NVFP4-Compact ocupa 17,33 GiB, de modo que un modelo de 35B (3B activos) mas el drafter de 0,46 GiB cabe en una GPU de consumo con 24 GB de VRAM, dejando margen para cache KV; es el caso de uso principal de la release.
- Serving con decodificacion especulativa: cargar `nvfp4/` o `nvfp4-compact/` junto con `dflash2/` y configurar la tabla `build.toml` del drafter permite reducir la latencia por token verificando varias propuestas por paso, util en servicios interactivos de chat.
- Reproducibilidad de artefactos: el repositorio registra el checkpoint de origen sin pesos (`345d467b117d1fd5eda9b879a5988de9ae5f47a7`) junto con la receta y el `build.toml`; sirve para auditar que el pack corresponde exactamente a ese commit del modelo base.
- Inferencia en entornos sin acceso a modelos grandes en BF16: al reducir el peso de ~70 GB (35B en BF16) a ~17-20 GiB en NVFP4, habilita ejecucion en estaciones de trabajo de una sola GPU.
- Evaluacion de cuantizacion NVFP4 frente al modelo base: al publicarse dos densidades (NVFP4 y NVFP4-Compact), se puede medir el compromiso entre tamano de pack y calidad de salida ejecutando ambas en el mismo runtime.
- Integracion en flujos de desarrollo basados en Zoomie: los proyectos que ya usan el runtime `dillon-blake/Zoomie` y su `build.toml` pueden anadir este modelo como dependencia de pack sin reconvertir pesos.
- El resto de casos propios del modelo base (generacion de codigo, agentes, atencion al cliente) no pueden detallarse con rigor: las capacidades del base Qwen3.6-35B-A3B no estan documentadas en la informacion disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta tamanos de pack (20,09 GiB, 17,33 GiB y 0,46 GiB) y la existencia de decodificacion especulativa, sin cifras de latencia, throughput ni metricas de calidad.

## Requisitos de hardware
- VRAM estimada para inferencia: el pack NVFP4 pesa 20,09 GiB y el NVFP4-Compact 17,33 GiB; a esos pesos hay que sumar el drafter (0,46 GiB) si se usa decodificacion especulativa y la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: no documentadas por el autor; por tamano de pack, encajan GPU de 24 GB o superiores (por ejemplo, RTX 4090, RTX 3090, L40S, A40) y, con mas margen y mayor rendimiento por token, A100 40/80 GB y H100.
- Encaje en GPU de consumo: el pack NVFP4-Compact (17,33 GiB) cabe en GPU de 24 GB con margen para cache KV; el NVFP4 estandar (20,09 GiB) tambien cabe pero con menos margen. No cabe en GPU de 16 GB ni de 12 GB.
- Opciones de despliegue: runtime Zoomie (unico soportado oficialmente, mediante `build.toml` con `[model] pack`); no hay instrucciones ni garantias de carga en vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible. La decodificacion especulativa con DFlash 2 se presenta como aceleracion, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / pack | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Zoomie (esta release) | 35B totales / 3B activos (segun denominacion del base) | no disponible | NVFP4 (20,09 GiB) y NVFP4-Compact (17,33 GiB), formato Zoomie | Apache-2.0 | Hugging Face, runtime Zoomie, 0 descargas al consultar |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B totales / 3B activos (segun denominacion) | no disponible | Pesos en precision original (no especificada) | Apache-2.0 (heredada por la release) | Hugging Face, repo oficial Qwen |
| DFlash 2 drafter (ZoomieProject) | no aplica (drafter auxiliar) | no disponible | Pack de 0,46 GiB | no disponible | Incluido en esta release |
| Otras alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion solida que permite la informacion disponible es entre esta release y su propio modelo base: misma licencia (Apache-2.0) y mismo checkpoint de origen, con la diferencia de que la release aplica cuantizacion NVFP4 y un formato de empaquetado propio, a cambio de descuentos de tamano de aproximadamente 3,5 a 4 veces frente a pesos BF16 no verificados.

## Limitaciones y advertencias
- Alcance de la cuantizacion: NVFP4 es 4 bits; no hay datos publicados de perdida de calidad frente al modelo base, ni de si el drafter afecta a la distribucion de salida.
- Dependencia de un runtime propio: los ficheros `model.zoomie` no son safetensors estandar; sin el runtime Zoomie no se pueden cargar, lo que limita la portabilidad frente a vLLM, llama.cpp, TGI u Ollama.
- Riesgo de alucinacion: no evaluado ni documentado en esta release; aplica el comportamiento del modelo base, pero no hay datos propios.
- Sesgos: no disponibles; no se ha publicado informacion sobre sesgos del modelo base ni del proceso.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no constan en la ficha, por lo que no se puede garantizar su uso en tareas multilingues o de contexto largo.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, creado el 21 de diciembre de 2026 y actualizado el 25 de diciembre de 2026; es una release muy reciente y sin validacion externa conocida.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del drafter DFlash 2, que la model card no indica explicitamente (solo dice que su card recoge autores y licencia).
- Reproducibilidad: el repositorio se apoya en un commit concreto del modelo base y en un `build.toml`; si el modelo base o el runtime cambian, la reconstruccion puede divergir.
- Uso en produccion: sin benchmarks ni especificaciones de hardware del autor, no hay garantias de latencia, throughput ni estabilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.6-35B-A3B-Zoomie
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime Zoomie: https://github.com/dillon-blake/Zoomie
- Commit del checkpoint de origen: `345d467b117d1fd5eda9b879a5988de9ae5f47a7` (en Qwen/Qwen3.6-35B-A3B)
- Cards por variante (dentro del repositorio): `nvfp4/README.md`, `nvfp4-compact/README.md` y `dflash2/README.md`
