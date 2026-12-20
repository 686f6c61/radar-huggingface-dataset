# plox99/Qwen4-35B-A3B-Russian-Fix-R3

## Resumen

Qwen4-35B-A3B-Russian-Fix-R3 es un adaptador LoRA de rango 1 publicado por el usuario plox99 sobre el modelo base Qwen4-35B-A3B (arquitectura `qwen4exp`, vocabulario de 248.320 tokens y dimensión oculta de 2048). El adaptador no es un modelo nuevo ni un ajuste entrenado por plox99: el LoRA original fue creado por 0xHgageface, derivado a su vez de LPFchan v3.1 eu_cyrl, y la aportación de plox99 consiste en la integración en el runtime Strata, las pruebas, los benchmarks y las guías de integración universal.

El propósito del adaptador es reducir las fugas de caracteres CJK, palabras híbridas y texto en inglés en las respuestas en ruso del modelo base, actuando únicamente sobre la cabeza de salida (`output.weight`) sin modificar la cuantización, el pack, el tokenizador ni la ventana de contexto del modelo base. Se distribuye como un fichero GGUF de tipo adaptador LoRA de 501.216 bytes, con tensores `output.weight.lora_a` [2048,1] y `output.weight.lora_b` [1,248320] en F16.

Su relevancia radica en que demuestra una técnica de corrección lingüística extremadamente ligera (rango 1, un solo tensor por dirección) aplicada en tiempo de ejecución sobre un modelo grande, con métricas de reducción de fugas medidas con bootstrap pareado y con despliegue verificado en producción sobre GPU Ampere de 48 GB con contexto de 2×524.288 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre la cabeza de salida de Qwen4-35B-A3B (`general.architecture = qwen4exp`) |
| Parametros totales | No disponible para el adaptador (501.216 bytes en disco); el modelo base se denomina Qwen4-35B-A3B pero el recuento no está verificado |
| Parametros activos | No disponible |
| Longitud de contexto | No definida por el adaptador; el modelo base opera con contexto verificado de 2×524.288 tokens en producción y 245.760 tokens en pruebas de operación |
| Tipos de cuantizacion | No disponible (el adaptador es F16; no modifica la cuantización del modelo base) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3, `general.type=adapter`, `adapter.type=lora`, `adapter.lora.alpha=1.0` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 1 con alpha 1.0 y escala efectiva 1.0 (`scale × alpha / rank = scale`), aplicado exclusivamente a la capa `output.weight` del modelo base. Los tensores tienen formas [2048,1] y [1,248320] en orden de dimensiones GGUF y precisión F16. El rango se infiere de las formas porque el fichero no incluye clave de metadatos de rango. El adaptador original fue entrenado por 0xHgageface a partir de LPFchan v3.1 eu_cyrl; no se dispone de información sobre el dataset, el número de tokens de entrenamiento ni el procedimiento de ajuste.

La integración requiere un runtime con soporte de LoRA GGUF sobre la cabeza de salida. La ruta verificada es Strata 0.1.75.2 con build personalizado para SM61 (Pascal) y una reconstrucción de Stage 1 para sm_86/CUDA 13.0 sobre servidores vGPU Ampere de 48 GB. No se declara soporte para AutoModel/PEFT y se advierte explícitamente de que no debe fusionarse el adaptador offline. Antes de usarlo es obligatorio verificar la geometría de la cabeza objetivo (248320/2048) y el mapeo completo de identificadores de token, ya que coincidir en dimensiones no es evidencia suficiente (`TOKENIZER_MAPPING_UNVERIFIED` para objetivos genéricos).

## Capacidades

- Corrección de fugas lingüísticas en ruso: reduce caracteres CJK, palabras híbridas y texto en inglés en la salida del modelo base.
- Aplicación en tiempo de ejecución sobre la cabeza de salida, sin alterar cuantización, pack, tokenizador ni contexto del modelo base.
- Compatible con decodificación especulativa DFlash2 del runtime (aceptación medida de 54,04 % con el adaptador frente a 54,28 % sin él).
- Operación con contexto muy largo: verificado en producción con 2×524.288 tokens y en pruebas de operación con 245.760 tokens.
- Soporte de agentes y coding heredado del modelo base, aunque con regresión medida en las pruebas E2E (ver limitaciones).
- Capacidades multilingües limitadas al ruso como idioma objetivo; el resto de capacidades del modelo base no se documentan en esta ficha.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento específicas del adaptador.

## Casos de uso

- Generación de texto en ruso con calidad controlada: el adaptador reduce las fugas de CJK un 78,2 % y las de inglés un 41,6 % por cada 1000 palabras visibles, lo que lo hace adecuado para asistentes y chatbots en ruso desplegados sobre el modelo base.
- Atención al cliente automatizada en ruso: con contexto de hasta 2×524.288 tokens en producción, el modelo puede mantener conversaciones multi-turno largas con documentación de referencia sin perder el idioma objetivo.
- Sistemas de recuperación aumentada (RAG) en ruso: la prueba de recuperación 3/3 con contexto cercano al límite (241.916 tokens) y reutilización en caliente del 99,998 % respalda su uso en pipelines de consulta sobre corpus extensos.
- Despliegue en servidores con GPU Ampere de 48 GB: la ruta verificada sobre RTX A6000-48Q vGPU con CUDA 13.0 y el parche `ru-lora-20261210.patch` permite poner el adaptador en producción sin cambiar el pack del modelo base.
- Evaluación de técnicas de corrección lingüística de bajo coste: el adaptador sirve como caso de estudio de LoRA de rango 1 sobre la cabeza de salida, con métricas reproducibles mediante bootstrap pareado y corrección de Holm.
- Integración en runtimes de inferencia con soporte de LoRA GGUF: útil para equipos que ya operan Strata y quieren añadir corrección de idioma sin reentrenar ni recuantizar el modelo.
- Investigación sobre fugas multilingües: los datos de stock frente a R3 (fugas CJK, híbridas y en inglés) permiten comparar el efecto de un adaptador mínimo sobre la distribución de salida.

## Benchmarks y rendimiento

Métricas de idioma en holdout de 64K de Stage 3 (base de investigación R0 = motor sin LoRA; por 1000 palabras visibles; bootstrap pareado por clústeres de 100 clústeres × 2000 réplicas, Holm):

| Metrica | Stock R0 | R3 | Delta [IC 95 %] |
|---|---:|---:|---|
| Spans CJK | 2,154 | 0,470 | −1,684 [−1,918, −1,456] (−78,2 %) |
| Caracteres CJK | 4,699 | 1,124 | −3,576 [−4,124, −3,043] (−76,1 %) |
| Palabras híbridas | 8,498 | 4,377 | −4,121 [−5,069, −3,240] (−48,5 %) |
| Híbridas confundibles | 5,894 | 3,247 | −2,647 [−3,278, −2,032] (−44,9 %) |
| Fuga de inglés | 91,855 | 53,675 | −38,180 [−55,728, −19,596] (−41,6 %) |
| Limpio y completo (300/brazo) | 19,67 % | 29,00 % | +9,33 pp [+5,67, +13,33] |

Solo completados, limpio: 24,08 % (n=245) → 35,95 % (n=242).

Agent coding y velocidad (A = producción histórica `764223d4…`, B = investigación `41e35800…` sin LoRA, C = B + R3):

| Experimento | Stock | R3 | Veredicto |
|---|---:|---:|---|
| E2E pareado 20×3 del 16.12 | 53/60 | 50/60 | NI **UNPROVEN** (límite inferior 95 % −16,667 pp) |
| Ratio mediano E2E C/A | 1,0 | 1,1486 | límite superior 95 % 1,3254 — **POINT_FAIL** |
| Tokens de salida | 78.594 | 90.410 | +15,03 % |
| Decodificación | 64,35 t/s | 64,00 t/s | −0,56 % |
| Aceptación DF2 | 54,28 % | 54,04 % | ≈ −0,44 % relativo |

Operaciones confirmadas (od5, 16–17.12.2026, contexto 245.760): arranque en frío cerca del límite con 241.916 tokens, prefill de 430,5 t/s, TTFT de 561,9 s, recuperación 3/3, reutilización en caliente del 99,998 %, soak de 3604 s con 777/777 comprobaciones, VRAM libre mínima de 596 MiB, sin Xid, OOM, NaN ni reinicios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en sí (501.216 bytes); el modelo base requiere el pack GGUF completo, cuyo tamaño no se detalla.
- GPU verificadas: Pascal SM61 (Quadro P5000, base de investigación) y Ampere sm_86 con vGPU RTX A6000-48Q de 48 GB en producción.
- Configuración de producción verificada: QEMU VM, NVIDIA RTX A6000-48Q vGPU 48 GB, driver 580.126.09 (GRID), CUDA 13.0, Intel Xeon Gold 6248R (16 núcleos, HT desactivado), 125–128 GiB de RAM, Ubuntu 24.04.4 LTS.
- Cabe en GPU de consumo: no verificado; solo se han validado Pascal SM61 y Ampere sm_86 de 48 GB.
- Opciones de despliegue: Strata 0.1.75.2 con `--lora qwen4-35b-a3b-ru-fix.gguf` y escala efectiva 1.0; build `538581f7…` para sm_86/CUDA 13.0 en geometría `q4_lite` (`WINDOW_MAX_T=64`). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 64,00 t/s con R3 frente a 64,35 t/s sin adaptador (−0,56 %); prefill de 430,5 t/s y TTFT de 561,9 s en contexto de 241.916 tokens; ratio mediano E2E de 1,1486 frente a la producción histórica.
- Pitfall de compilación: la geometría CMake por defecto (`flash_next`) falla con el pack GSQ-RCO IQ3_S (`native experts: expert geometry is not whole blocks`); debe usarse la receta `q4_lite`/`W64` documentada en `PORTING.md`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Russian-Fix-R3 (adaptador) | LoRA rango 1 sobre cabeza de salida; base 35B-A3B no verificado | Heredado del base; 2×524.288 verificado en producción | Reduce fugas CJK 78,2 % e inglés 41,6 %; regresión E2E no descartada | Apache 2.0 | Hugging Face (112 descargas, 1 like) |
| 0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA | LoRA original del que deriva R3 | No disponible | No disponible | No disponible | Hugging Face (upstream) |
| Qwen4-35B-A3B (base, sin adaptador) | 35B-A3B según denominación, no verificado | No disponible | Fugas CJK 2,154 spans y EN 91,855 por 1000 palabras | No disponible | Requerido como base para el adaptador |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Regresión en coding no descartada: la cualificación falló (35/40), el E2E pareado queda como NI UNPROVEN y el ratio mediano como POINT_FAIL. Las afirmaciones de "cero degradación" y "compatibilidad garantizada" son falsas.
- No probado: MTP × LoRA, caché de conversación de 2 slots × LoRA, límite completo de 245.760, saturación de bytes de 32 GiB, estabilidad multidía, reinicio, otras cuantizaciones, GPUs distintas de las verificadas (Pascal SM61 y Ampere sm_86 de 48 GB vGPU) y otros motores.
- `TOKENIZER_MAPPING_UNVERIFIED`: no se autoriza el acoplamiento universal automático sin un mapa completo de identificadores de token propio.
- Los números operativos de Pascal (P5000) no son transferibles a otras GPU.
- No debe fusionarse el adaptador offline; requiere un runtime con soporte de LoRA GGUF sobre la cabeza de salida.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; el adaptador solo actúa sobre la distribución de salida, no sobre el conocimiento del modelo base.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas, pero el modelo base y el adaptador upstream pueden tener condiciones propias no detalladas.
- Despliegue en producción realizado por decisión del propietario (`OWNER_OVERRIDE_AGENT_E2E`) con las compuertas de coding y E2E abiertas; rollback con `RESTORE-A` marcado como `RECIPE_UNTESTED`, reinicio `NOT_TESTED` y visión `NOT_RUN` en uno de los equipos.

## Enlaces

- Hugging Face: https://huggingface.co/plox99/Qwen4-35B-A3B-Russian-Fix-R3
- Adaptador upstream: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Commit upstream: `289a2b35907041f16ecad96db824991f54ffd7ed`
- Fichero: `qwen4-35b-a3b-ru-fix.gguf` (SHA-256 `d8d2c8702883a8502660d10b7a076bda4415c3e3a5a9b906ea432ddceae9d62a`)
- Documentación en el repo: `INTEGRATION_HUMA…` (referencia truncada en la información disponible), `PORTING.md`, `benchmark-summary.json`, `SHA256SUMS.txt`
