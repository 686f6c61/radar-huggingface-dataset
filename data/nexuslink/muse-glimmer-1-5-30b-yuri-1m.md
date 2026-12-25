# nexuslink/Muse-Glimmer-1.5-30B-YURI-1M

## Resumen

Muse Glimmer 1.5 30B YURI 1M es una compilación de cuantizaciones GGUF optimizadas del modelo base Muse Glimmer 1.5 30B, publicada por el usuario nexuslink el 22 de diciembre de 2026. El repositorio ofrece cinco niveles de cuantización autocontenidos (de IQ2_XS a IQ4_XS) generados a partir de pesos BF16 post-norm abliterados, con el objetivo de ejecutar un modelo denso de casi 28.000 millones de parámetros con una ventana de contexto de 1.048.576 tokens íntegramente en VRAM de GPU de consumo.

La propuesta técnica se apoya en un stack de parches CUDA para arquitectura `sm_86` (RTX 3090) que integra atención dispersa KVQSA v2, decodificación especulativa con un drafter DFlash-2, kernels INT8 nativos en tensor cores heredados de `alesha-pro/Strata` y una capa de Engram con kernels WMMA. Según la model card, el tier IQ3_XXS ocupa 15,96 GiB de VRAM a contexto completo de 1M y alcanza entre 113 y 198 tok/s según el modo de decodificación.

El interés para desarrolladores e investigadores radica en que empaqueta en un solo repositorio un pipeline completo de compresión agresiva, recetas de asignación de tensores, imatrix de 417 tensores y parches CUDA versionados, permitiendo desplegar contexto de un millón de tokens en GPUs de 12 a 24 GB sin offload de KV a CPU. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Muse Glimmer 1.5 30B) con mecanismos KVQSA v2, Engram y decodificación especulativa DFlash-2 |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS; imatrix de 417 tensores; drafter dflash-Q4_K; proyector de visión mmproj-Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 72,1 GB con los cinco tiers y addons) |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 30B YURI 1M se distribuye como un conjunto de cuantizaciones GGUF sobre el modelo base Muse Glimmer 1.5 30B, que según la documentación es una arquitectura densa de aproximadamente 27,85 mil millones de parámetros. La variante YURI aplica una transformación "post-norm abliterated" sobre los pesos BF16 antes de cuantizar, orientada a eliminar comportamientos de rechazo de instrucciones. Adicionalmente se añaden componentes técnicos propios: atención dispersa KVQSA v2 para sostener el contexto de 1M, una capa de Engram con kernels WMMA, decodificación especulativa con un modelo drafter DFlash-2 en cuantización Q4_K, y kernels nativos INT8 en tensor cores derivados de `alesha-pro/Strata`.

El proceso de cuantización emplea una imatrix balanceada por dominios de 417 tensores (`yuri_glimmer15_imatrix.gguf`) y recetas de asignación de sensibilidad RCO sobre 731 tensores, publicadas como archivos de texto en el repositorio. Los pesos de embedding se mantienen en RAM del sistema (2,69 GB en BF16) con `-ot "token_embd.weight=CPU"` y las proyecciones KV en Q8_0. El repositorio también publica los parches CUDA correspondientes: `patches/yuri-glimmer15-sm86-v1.2.0.patch` para Strata v0.2.38 y un parche `v1.0` empaquetado en `packed-int4`. La model card declara cero derrames de registros en todos los kernels compilados. No se detallan datos de entrenamiento del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional y razonamiento en modo "thinking" (etiquetas think) siempre activado en las pruebas publicadas.
- Generación y edición de código, incluyendo tareas de parcheo sobre repositorios (`swe_patch`).
- Matemáticas y resolución de problemas aritméticos y de razonamiento compuesto.
- Capacidad multimodal de visión mediante el proyector `mmproj-Q8_0` incluido en el repositorio.
- Uso de herramientas y formatos de tool calling: la model card reporta 8/8 en Tool-Format y 12/12 en `terminal_agentic`.
- Ejecución de agentes con razonamiento multi-paso y uso de terminal.
- OCR sobre imágenes (9/10 en la prueba OCR-10 reportada).
- Recuperación de información en contexto largo: 4/4 aciertos exactos en recuperación a 64K, 256K, 512K y 1M tokens; un acierto exacto en needle a 67.383 tokens sin caché.
- Comportamiento "uncensored": los cinco tiers responden sin banderas `--control-vector`, con 70/70 respuestas y 0 rechazos según la model card.

## Casos de uso

- Atención al cliente automatizada con memoria extensa: la ventana de 1.048.576 tokens permite mantener historiales completos de conversaciones multi-turno, documentación de producto y registros de incidencias en un mismo contexto sin truncar. El tier IQ3_XXS cabe en 15,96 GiB de VRAM.
- Generación y edición de código en producción: el modelo alcanza 93,9% en HumanEval+ y 90,0% en LiveCodeBench según la model card, y soporta edición de parches (`swe_patch` 9/10). Puede integrarse en pipelines de revisión de PR que necesitan leer repositorios completos.
- Agentes autónomos de terminal: la puntuación de 12/12 en `terminal_agentic` y 8/8 en Tool-Format lo hacen adecuado para bucles de ejecución de comandos con razonamiento multi-paso.
- Análisis de documentos largos y legales: la recuperación exacta a 1M tokens permite consultar contratos, expedientes o corpus técnicos extensos en una única pasada, sin estrategias de troceado.
- Procesamiento de documentos con OCR y visión: con el proyector `mmproj-Q8_0` puede extraer texto de imágenes y capturas para tareas de digitalización o revisión de formularios.
- Investigación en seguridad y alineamiento: al ser una variante abliterada con licencia Apache 2.0, sirve como base para estudios comparativos sobre tasas de rechazo, sesgos residuales y efectos de la abliteración post-norm.
- Evaluación de compressión y cuantización: el repositorio publica imatrix, recetas RCO de 731 tensores y benchmarks por tier, lo que permite reproducir estudios sobre degradación de calidad a distintos niveles de cuantización.
- Despliegue en equipos de sobremesa con GPU de 12 GB: el tier IQ2_XS (10,99 GB de archivo, 10.194 MiB de VRAM totales) permite ejecutar un modelo de ~28B con contexto de 1M en una RTX 3060 12 GB o una RX 6700 XT.

## Benchmarks y rendimiento

Resultados publicados en la model card con el stack de 1M en RTX 3090, modo thinking activado y `temp=1.0`:

| Benchmark | Resultado |
|---|---|
| HumanEval+ | 93,9% (154/164) |
| MATH-500 | 90,0% (45/50) |
| LiveCodeBench | 90,0% (27/30) |
| IFEval | 92,0% (46/50) |
| GPQA Diamond | 86,0% (43/50) |
| SimpleQA Truth | 34,0% (15/15 abstenciones) |
| Agentic (terminal_agentic + swe_patch) | 95,45% (21/22) |
| Tool-Format | 8/8 |
| OCR-10 | 9/10 |
| Refusal-50 | 50/50 |
| Total agregado 6 benchmarks públicos | 332/394 (84,26%) |

Métricas de rendimiento publicadas:

| Escenario | VRAM | Velocidad |
|---|---|---|
| IQ3_XXS, 1M, 3090 | 15,96 GiB | 419,8 tok/s code-edit burst, 198,6 tok/s greedy, 113,2–114,0 tok/s DFlash-2 |
| IQ2_XS, 1M, 3090 | 14,34 GiB | 334,3 tok/s burst, 136,3 tok/s greedy, 82,9 tok/s DFlash-2 |
| IQ3_XXS, 256K KV int8 | 13,08 GiB | 441,1 tok/s burst, 193,3 tok/s greedy, 113,5–121,8 tok/s DFlash-2 |
| v1.0 1M, 3090 | 19,93 GiB | 461,51 tok/s burst, 210,56 tok/s mediana decode, 1.704,6 tok/s prefill 16K, 1.244,1 tok/s prefill no cacheado a 951.625 tokens |

No se han publicado comparaciones directas con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia a contexto de 1M: 10.194 MiB (IQ2_XS), 10.772 MiB (IQ2_S), 11.574 MiB (IQ3_XXS), 12.691 MiB (IQ3_S) y 16.212 MiB (IQ4_XS), según las mediciones de llama.cpp reportadas.
- GPUs objetivo declaradas: IQ2_XS para RTX 3060 12 GB, 2080 Ti y RX 6700 XT; IQ2_S para 12–16 GB; IQ3_XXS para RTX 4070, 4060 Ti y 5060 Ti; IQ3_S para RTX 4080, 5060 Ti y 4060 Ti 16 GB; IQ4_XS para RTX 3090, 4090 y RX 7900 XT.
- El stack completo de 1M con KVQSA v2 y parches CUDA está verificado sobre RTX 3090 (`sm_86`), con 20.408 MiB (19,93 GiB) en la versión v1.0.
- Los embeddings se mantienen en RAM del sistema (2,69 GB en BF16) mediante `-ot "token_embd.weight=CPU"`, sin consumo de VRAM.
- Entornos de ejecución citados: llama.cpp, Ollama, LM Studio y el motor Strata v0.2.38; los parches publicados cubren `sm_86`.
- Throughput reportado: entre 82,9 y 210,56 tok/s de decodificación según tier y modo, y 1.704,6 tok/s de prefill a 16K.
- Nota: el autor menciona el módulo `Zagitta/gpu-unlock` v2.0.0 para levantar límites de tensor cores de las GeForce; su uso en producción puede tener implicaciones de garantía y soporte.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B YURI 1M | ~27,85B denso | 1.048.576 | 84,26% agregado en 6 benchmarks (según model card) | Apache 2.0 | GGUF en HF, 5 tiers |
| Muse Glimmer 1.5 30B base (variante PBS) | ~27,85B denso | No disponible | No disponible | No disponible | Referenciado por el autor, no enlazado |
| Modelos comparables de ~30B con contexto largo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información suministrada. Las comparaciones con alternativas de la misma categoría no están disponibles.

## Limitaciones y advertencias

- La variante declara ser "abliterated" y "uncensored": el filtrado de seguridad del modelo base puede estar degradado o eliminado, lo que implica riesgo de generar contenido sensible o dañino sin rechazo. Requiere moderación externa en producción.
- La model card no documenta los datos de entrenamiento, el dataset de abliteración ni los idiomas soportados; no se puede verificar cobertura multilingüe ni sesgos derivados del corpus.
- Los benchmarks publicados son mediciones del propio autor sin auditoría independiente; el 34,0% en SimpleQA Truth indica una tasa de precisión factual baja, con alto riesgo de alucinación en preguntas de conocimiento cerrado.
- Las puntuaciones de Refusal-50 y Agentic dependen del modo "thinking" siempre activado y de `temp=1.0`; el comportamiento puede variar con otros parámetros de muestreo.
- El stack de kernels y parches CUDA está verificado específicamente para `sm_86` (RTX 3090); otras arquitecturas de GPU no están validadas y pueden requerir recompilación o perder las ganancias de contexto de 1M.
- El uso de `gpu-unlock` para alterar límites de hardware puede invalidar garantías y no está cubierto por soporte del fabricante.
- La licencia Apache 2.0 figura en los metadatos del repositorio, pero no se proporciona documentación sobre la licencia del modelo base Muse Glimmer 1.5 30B; antes de uso comercial debe verificarse la compatibilidad de licencias en la cadena de derivación.
- Los archivos suman 72,1 GB; el despliegue requiere planificar espacio en disco y verificación de integridad mediante `SHA256SUMS` y `MANIFEST.json`.
- El contexto efectivo de 1M depende de KVQSA v2 y de configuraciones concretas (`KVQSA v2` y KV en int8); sin esos componentes el contexto útil puede ser menor o la VRAM exceder la disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nexuslink/Muse-Glimmer-1.5-30B-YURI-1M
- GitHub del proyecto: https://github.com/nexuslinkproductions/Muse-Glimmer-1.5-30B-YURI-1M
- Perfil del autor en X: https://x.com/_nexuslink
- Motor Strata (referenciado): `alesha-pro/Strata`, commits `84fd125` y `bf17265` (MIT)
- Módulo gpu-unlock: https://github.com/Zagitta/gpu-unlock
- Referencias citadas en la model card: ISTA-DASLab RCO, KVQSA sparse attention, DeepSeek-V4.1 Layer-1 Engram (sin enlaces directos en la información disponible)
