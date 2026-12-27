# SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF

## Resumen

Qwen4-35B-A3B-Dflash2-GGUF es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario SuperLogic sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de lenguaje de arquitectura MoE (Mezcla de Expertos) con 35.037.607.040 parámetros totales, 300.000 tokens de contexto nativo (extensible a 524.288 mediante configuración) y soporte para inglés y chino. La licencia es Apache 2.0.

El repositorio no es una cuantización nueva, sino un reempaquetado del cuantizado GSQ-RCO IQ3_XXS de ISTA-DASLab en una disposición de pesos denominada trunk-40, acompañada de una cabeza borrador DFlash2 y un perfil de enrutamiento de expertos. La propuesta del autor es ejecutar el modelo en una GPU de portátil de 8 GB de VRAM mediante su propio motor de inferencia (Flash2, alojado en GitHub), con decodificación especulativa y una cadena de búsqueda de sufijos de 16 posiciones.

La relevancia del repositorio radica en que documenta métricas de rendimiento medidas en hardware de consumo (RTX 4060 Laptop de 8 GB): 110 tok/s en chat, 200 tok/s en edición de código y 111,5 tok/s con 247.855 tokens de contexto activos. No obstante, el propio autor advierte de que esas cifras dependen de su motor y de una configuración concreta de parámetros, y no se obtienen con llama.cpp, Ollama u otros runtimes GGUF genéricos. El repositorio acumula 10.931 descargas y 10 likes a fecha de 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mezcla de Expertos) |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible |
| Longitud de contexto | 300.000 tokens (307.200 en la configuracion medida); 524.288 con `--max-context 524288` |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (tronco principal); IQ4_NL (tabla de memoria n-gram/PLE); K/V en fp16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors mencionado en tags del Hub; repo de 45,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con capas de mezcla de expertos (MoE), según indican los tags del repositorio. Esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO; dichos datos figuran como no disponibles.

La contribución específica de este repositorio es de formato y despliegue, no de entrenamiento. El autor indica que la numeración del cuantizado no cambia respecto al IQ3_XXS de ISTA-DASLab: se reorganizan los pesos en la disposición trunk-40 que carga directamente el motor Flash2, se añade una cabeza borrador DFlash2 para decodificación especulativa y se incluye un perfil de enrutamiento de expertos por capa. Según la documentación del repositorio, las innovaciones técnicas son la decodificación especulativa con borrador de sufijos (suffix drafter), una cadena de búsqueda de 16 posiciones, poda de fallos de bajo abanico y una caché de expertos por capa con slots residentes en VRAM. Se mencionan además dos rutas de ejecución: los shards estándar en `standard/` (cargables por cualquier runtime compatible con Qwen4, sin las velocidades optimizadas) y los ficheros raíz (`trunk40`, `packs/`, `dflash2/`, `expert-profile`) que solo carga el motor Flash2.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Edición y modificación de código, con un caso medido de edición de un HTML de 259 líneas.
- Contexto largo: 300.000 tokens nativos, con ejecución estable documentada a 247.855 tokens activos.
- Decodificación especulativa mediante borrador de sufijos y cadena de búsqueda de 16 posiciones (solo con el motor Flash2).
- Carga de expertos con caché por capa, perfil de enrutamiento y streaming desde RAM fijada (pinned).
- Compatibilidad con endpoints OpenAI mediante el motor Flash2 (el repositorio indica `endpoints_compatible`).
- Capacidades de agente, tool calling o vision: no documentadas en la información disponible.

## Casos de uso

- Inferencia local en portátiles con GPU de 8 GB: el modelo está calibrado para una RTX 4060 Laptop de 8.188 MiB de VRAM con 32 GB de RAM. Permite ejecutar un MoE de 35.000 millones de parámetros en hardware de consumo sin depender de la nube, a cambio de instalar el motor Flash2.
- Edición de código asistida en el editor: con el borrador de sufijos activo, el modelo alcanza 200 tok/s en ediciones sobre código ya presente en el contexto, un escenario frecuente en tareas de refactorización donde la mayor parte del código ya se ha visto en la petición.
- Asistentes conversacionales de código con contexto muy largo: con 247.855 tokens activos a 111,5 tok/s, el modelo puede mantener sesiones sobre repositorios o archivos extensos sin recortar el contexto.
- Generación de documentación y texto en inglés y chino: el caso de chat y prosa mide 110 tok/s (2.529 tokens en 27 segundos), adecuado para tareas de redacción extensa en esos dos idiomas.
- Experimentación en decodificación especulativa: el repositorio documenta los parámetros exactos (`WIN_MAX_T 16`, `--lookup-max-t 16 --lookup-sizes 4,8,12,16`, `QWEN4_SUFFIX_MIN/MAX_MATCH=24`) y los efectos medidos, lo que lo convierte en una base reproducible para investigar sobre borradores de sufijos en MoE.
- Evaluación de cuantización de bajo bit para MoE: la combinación IQ3_XXS en el tronco e IQ4_NL en la tabla de memoria de 11,5 GB frente a los 40,96 GB en BF16 permite estudiar calidad y memoria de un MoE grande en GPU pequeña.
- Servicio local compatible con la API de OpenAI: el motor Flash2 expone un endpoint compatible con OpenAI, útil para integraciones locales de desarrollo sin coste de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos provienen de mediciones de rendimiento del autor en una RTX 4060 Laptop de 8.188 MiB:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad media (sesion real, no-thinking) | 153,1 tok/s | RTX 4060 Laptop 8 GB |
| Pico a 3 segundos | 217,7 tok/s | RTX 4060 Laptop 8 GB |
| Tasa de acierto de cache de expertos | 94,8% | Perfil de sesion real |
| Chat / prosa | 110 tok/s | 2.529 tokens en 27 s |
| Edicion de codigo | 200 tok/s | HTML de 259 lineas, 2,18x sobre arranque limpio |
| Prefill | 1.300+ tok/s | Prompts cortos |
| Prefill en prompt de 247K | 650 tok/s | Contexto completo |
| Decodificacion con 247.855 tokens | 111,5 tok/s | Cache de expertos al 71,6% |
| Cambio de lookup amplio | 128,9 a 200,3 tok/s | Ediciones reales de codigo |
| Cache por capa | 46% a 82% | `--expert-cache-per-layer` |

## Requisitos de hardware

- VRAM: la configuracion medida usa 8.188 MiB (8 GB) de VRAM con K/V en fp16, 4.096 celdas de cache residentes y unos 900 MiB reservados libres (`--vram-reserve-mib 900`).
- RAM: 32 GB, repartidos entre 2,5 GiB de K/V en pinned, 12 GiB de expertos y cache de paginas.
- GPU soportadas: NVIDIA con 8 GB de VRAM o mas y compute capability sm_89 o superior; driver 621.47 probado.
- Sustitucion de cuantizacion: la cuantizacion K/V en int8 se midio 2 veces mas lenta (37,5 frente a 91,8 tok/s); `--kv-grow` no esta disponible en Windows por ausencia de VMM.
- Opciones de despliegue: motor Flash2 (recomendado por el autor para las velocidades medidas); los shards de `standard/` pueden cargarse en llama.cpp o cualquier runtime compatible con Qwen4, a velocidades normales.
- Sistema operativo: Windows 10/11 o Linux; Python 3.12+.
- Throughput estimado: 110 tok/s en chat, 200 tok/s en edicion de codigo y 111,5 tok/s a contexto de 247K tokens, siempre con el motor Flash2 y los flags documentados.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada, salvo la referencia al cuantizado de origen:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-GGUF | 35,0B | 300K (524K configurable) | IQ3_XXS + IQ4_NL | Apache 2.0 | Incluye borrador DFlash2 y perfil de expertos; requiere motor Flash2 para las velocidades anunciadas |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | no disponible | no disponible | GSQ-RCO IQ3_XXS | no disponible | Cuantizado de origen, sin empaquetado trunk-40 ni borrador |
| Qwen/Qwen4-35B-A3B | 35,0B | no disponible | BF16 (original) | no disponible | Modelo base |

## Limitaciones y advertencias

- Las velocidades de 110 a 200 tok/s y la ejecución a 300K de contexto descansan en el motor Flash2, en flags concretos y en hardware medido; con llama.cpp, Ollama u otro runtime GGUF genérico se obtiene "velocidad ordinaria", según el propio autor.
- Los ficheros de `standard/` y los ficheros raíz (trunk-40, packs, dflash2) no son intercambiables.
- El modelo solo declara inglés y chino; no hay soporte documentado de español.
- No hay resultados de benchmarks académicos en la información disponible, por lo que la calidad frente a alternativas no está verificada por datos independientes.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Al ser un repositorio de reempaquetado, la evaluación de seguridad y de licencia debe remitirse al modelo base Qwen/Qwen4-35B-A3B y al cuantizado de ISTA-DASLab; el repositorio declara Apache 2.0.
- Requiere 32 GB de RAM y configuración manual de parámetros; el uso de int8 en K/V y `--kv-grow` en Windows están documentados como vías muertas.
- El nivel de confianza en los perfiles de enrutamiento y la cabeza borrador no se cuantifica en la documentación; el autor advierte de que estas piezas son específicas de su motor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizado de origen: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Flash2 y pasos de reproduccion: https://github.com/zgsndzq/qwen4-35b-flash2
- Captura de 153 tok/s y pico de 218: https://raw.githubusercontent.com/zgsndzq/qwen4-35b-flash2/main/docs/copydrafter/nonthink-153toks-peak218.png
