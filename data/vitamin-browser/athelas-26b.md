# vitamin-browser/athelas-26b

## Resumen

Athelas-26B (`v99-s6`, Harness-11) es un adaptador LoRA de rango 64 desarrollado por vitamin-browser sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientado a la desminificación de JavaScript/TypeScript, la recuperación de nombres de propiedades y la reconstrucción de la estructura de ficheros (componente denominado Module Architect) dentro del pipeline SourceMedic. El adaptador se publica en formato PEFT (safetensors) con un repositorio de 43,1 GB y licencia Apache-2.0.

El problema que resuelve es específico: dado código JavaScript ofuscado o minificado (por ejemplo, salida de bundlers o de builds de producción), el modelo genera código equivalente con nombres de propiedades y estructura de módulos reconstruidos. La relevancia actual radica en que el autor publica una batería de evaluación de cinco puertas (Blind Lockbox v1, Architect 80, Bench-v2, Chrome v0 y Wide Bench) con métricas reproducibles frente a la versión de producción anterior (`v98-s8`), incluyendo validación de equivalencia estricta y ausencia de colisiones de nombres.

La arquitectura subyacente es la del modelo base Inkling-2-Mini, del que no se detallan parámetros ni contexto en la información proporcionada; el sufijo "26B" del nombre del adaptador no viene acompañado de especificaciones verificables en la model card. El pipeline declarado en Hugging Face es `image-text-to-text`, aunque la model card describe únicamente tareas de análisis y transformación de código.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64) sobre el modelo base `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible |
| Parametros totales | no disponible (el nombre del adaptador indica 26B, sin confirmación en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 entrenado sobre `thinkingmachines/Inkling-2-Mini` mediante Tinker, con dos artefactos publicados: el estado de entrenamiento (`athelas-v99-r64-h11-eqpen-prop-oss-step6-state`) y los pesos del sampler (`athelas-v99-r64-h11-eqpen-prop-oss-step6`). El entrenamiento se realizó con el harness SourceMedic en el commit `703aca2` (Harness-11), que introduce penalizaciones equilibradas de `--split/ext/dup-invalid-penalty 0.45`, una fracción de lote de propiedades de `0.40`, paridad de prompts Architect con `--use-live-prompts`, una guarda de colisión `taken_prop_names` y validación estricta de `duplicate_path`.

Los datos de entrenamiento son 100 % código abierto de GitHub con licencias permisivas (MIT, Apache-2.0, BSD, ISC), con un protocolo de RL de una sola época (`<= 1.00x`) gestionado mediante `r64_seen_ledger.py`; la ola `wave99-h11` aportó 120/120 filas nuevas y sin solapamiento con el conjunto Blind Lockbox. No se especifica el número total de tokens ni la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales.

## Capacidades

- Desminificación de JavaScript y TypeScript: reconstrucción de código legible a partir de artefactos ofuscados o minificados.
- Recuperación de nombres de propiedades: renombrado coherente de propiedades con métricas de F1 de subtokens y F1 sobre propiedades renombradas.
- Reconstrucción de estructura de ficheros (Module Architect): asignación de ficheros y rutas únicas a partir de un bundle, con validación de rutas duplicadas.
- Evaluación de equivalencia estricta: el harness reporta tasa STRICT y número de colisiones de nombres (0 colisiones en los 123 activos de desminificación evaluados).
- Procesamiento de código con fidelidad funcional verificada en navegador (BrowserPassed 24/24 en Chrome v0).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitado a inglés en la metadata del modelo; el código fuente analizado puede contener otros idiomas en comentarios o cadenas, sin datos verificables.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible; el pipeline declarado es `image-text-to-text` pero la model card no describe capacidades de visión.

## Casos de uso

- Auditoría de seguridad de bundles de producción: dado un fichero JavaScript minificado de un sitio web, el modelo reconstruye nombres de propiedades y estructura de módulos para facilitar la revisión de código sospechoso. Adecuado por su entrenamiento específico en desminificación con equivalencia estricta verificada.
- Recuperación de código fuente a partir de builds de producción: cuando se ha perdido el repositorio original, el modelo permite reconstruir una aproximación legible de los módulos y sus rutas, usando el componente Architect con validación de rutas únicas.
- Análisis de librerías de terceros sin source maps: el modelo reconstruye la organización de ficheros y propiedades de paquetes ofuscados, útil para integrar código legado en pipelines modernos.
- Detección de código malicioso en extensiones de navegador: la métrica Chrome v0 (24/24 BrowserPassed) sugiere que el modelo produce código que sigue funcionando en el navegador tras la desminificación, lo que permite ejecutar y analizar el código reconstruido en un entorno controlado.
- Generación de source maps aproximados: el modelo puede producir una estructura de módulos y nombres de propiedades que sirve como base para reconstruir source maps perdidos y mejorar la depuración de errores en producción.
- Migración de código legado minificado a un estilo mantenible: al recuperar nombres de propiedades (Prop F1 del 68,50 % sobre propiedades renombradas en Bench-v2), el código resultante es más mantenible para equipos que heredan bundles sin fuentes.
- Evaluación reproducible en CI: el harness SourceMedic con sus métricas (STRICT, colisiones, vF1, Prop F1) permite integrar el adaptador en un pipeline de evaluación automática de herramientas de desminificación.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando `v99-s6` (nuevo) frente a `v98-s8` (producción anterior):

| Benchmark | Metrica | v98-s8 | v99-s6 | Delta |
|---|---|---:|---:|---:|
| Blind Lockbox v1 — Architect (40 OSS no vistos) | Mean Reward | 0,3262 | 0,3724 | +0,0462 (+14,2 % rel.) |
| Blind Lockbox v1 — Architect | Valid Rate | 70,0 % | 75,0 % | +5,0 pp |
| Blind Lockbox v1 — Architect | Path F1 | 0,1570 | 0,1932 | +0,0362 (+23,1 % rel.) |
| Blind Lockbox v1 — Architect | ARI | 0,2978 | 0,3307 | +0,0329 |
| Blind Lockbox v1 — Deobf (30 OSS no vistos) | STRICT / colisiones | 100,0 % / 0 | 100,0 % / 0 | 0 |
| Blind Lockbox v1 — Deobf | Verified vF1 / Prop F1 | 36,47 % / 12,16 % | 35,63 % / 10,84 % | -0,84 / -1,32 pp |
| Architect 80 (Live Prompts `703aca2`) | Valid Rate | 90,0 % | 92,5 % | +2,5 pp |
| Architect 80 (Live Prompts) | Mean Reward / ARI | 0,5389 / 0,4381 | 0,5613 / 0,4396 | +0,0224 / +0,0015 |
| Architect 80 (Live Prompts) | Path F1 | 0,4635 | 0,4772 | +0,0137 |
| Architect 80 (Legacy Prompts) | Mean Reward | 0,4919 | 0,5153 | +0,0234 |
| Bench-v2 (51 activos + 32 Chrome Parity) | Prop Subtoken F1 | 34,85 % | 37,49 % | +2,64 pp |
| Bench-v2 | Prop F1 \| Renamed | 64,92 % | 68,50 % | +3,58 pp |
| Bench-v2 | Soft Prop F1 / uPropF1 | 38,84 % / 43,66 % | 40,66 % / 45,36 % | +1,82 / +1,70 pp |
| Bench-v2 | Verified vF1 / Exact | 56,67 % / 41,83 % | 57,63 % / 42,09 % | +0,96 / +0,26 pp |
| Bench-v2 | Reno Cov / STRICT / Colisiones | 99,13 % / 51/51 / 0 | 99,20 % / 51/51 / 0 | +0,07 pp / 0 |
| Chrome v0 (24 casos) | Subtoken F1 / Exact | 58,28 % / 51,74 % | 59,45 % / 52,33 % | +1,16 / +0,59 pp |
| Chrome v0 | Obfuscated sF1 / Exact | 61,28 % / 57,06 % | 62,75 % / 58,50 % | +1,47 / +1,44 pp |
| Chrome v0 | Verified / BrowserPassed | 24/24 / 24/24 | 24/24 / 24/24 | 0 errores |
| Wide Bench (42 activos) | Exact / Verified vF1 / RenCov | 44,42 % / 56,54 % / 97,72 % | 44,96 % / 56,58 % / 97,80 % | +0,54 / +0,04 / +0,08 pp |
| Wide Bench | STRICT / Colisiones / Prop F1 | 42/42 / 0 / 47,38 % | 42/42 / 0 / 46,14 % | 0 / -1,24 pp |

No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 43,1 GB en safetensors (adaptador PEFT de rango 64), lo que indica que se distribuyen pesos de gran tamaño o estados auxiliares; la VRAM exacta de inferencia no está disponible.
- Modelo base requerido: `thinkingmachines/Inkling-2-Mini`, cuyos requisitos de VRAM no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT basado en `peft`, requiere cargar el modelo base con la librería `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athelas-26B (`v99-s6`) | no disponible (nombre: 26B) | no disponible | Desminificación JS/TS + reconstrucción de módulos (LoRA r64) | Apache-2.0 | Hugging Face, 250 descargas, 1 like |
| `thinkingmachines/Inkling-2-Mini` | no disponible | no disponible | Modelo base multimodal (pipeline `image-text-to-text`) | no disponible | Hugging Face (referenciado como base) |
| Otros modelos de desminificación de JavaScript | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos públicos sobre alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto en métricas absolutas: Prop F1 sobre todas las propiedades se sitúa en torno al 46-47 % en Wide Bench y 10-12 % en Blind Lockbox v1 (Deobf), lo que limita la calidad de la recuperación de nombres sin revisión humana.
- Regresión frente a la versión anterior en algunas métricas: Prop F1 en Blind Lockbox Deobf (-1,32 pp) y Wide Bench (-1,24 pp), y Verified vF1 (-0,84 pp) en Blind Lockbox.
- El modelo está entrenado exclusivamente con código OSS permisivo (MIT, Apache-2.0, BSD, ISC); su comportamiento sobre código propietario o de licencias restrictivas no está evaluado.
- Metadata en inglés (`en`): el soporte de otros idiomas en comentarios o cadenas no está verificado.
- La recreación de código fuente puede reproducir fragmentos con licencias de terceros; es necesario auditar el origen del código de entrada antes de redistribuir la salida.
- No se documentan políticas de uso, evaluación de sesgos ni riesgos de alucinación de código (por ejemplo, generación de llamadas a APIs inexistentes) en la información disponible.
- El pipeline declarado (`image-text-to-text`) no concuerda con las capacidades descritas en la model card; podría tratarse de una clasificación incorrecta o incompleta en el Hub.
- Dependencia de un checkpoint concreto del harness (`703aca2`): los resultados de la model card solo son reproducibles con esa versión del pipeline SourceMedic.
- La licencia Apache-2.0 del adaptador no clarifica la licencia del modelo base `Inkling-2-Mini`, que debe verificarse antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/vitamin-browser/athelas-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Estado de entrenamiento Tinker (pub): `tinker://54548863-5981-5b5a-b183-e89325596745:train:0/weights/athelas-v99-r64-h11-eqpen-prop-oss-step6-state`
- Pesos del sampler Tinker (pub): `tinker://54548863-5981-5b5a-b183-e89325596745:train:0/sampler_weights/athelas-v99-r64-h11-eqpen-prop-oss-step6`
- Ancla de seguridad de producción anterior (`v98-s8`): `tinker://736397c5-7208-56f4-b4e9-fa51704016b4:train:0/weights/athelas-v98-r64-h11-duppen-prop-oss-step8-state`
- Repositorio SourceMedic (commit `703aca2`, Harness-11): no se proporciona URL en la información disponible.
