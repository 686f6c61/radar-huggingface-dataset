# spellbreak/Inkling-2-Mini-uncensored

## Resumen

Inkling-2-Mini-uncensored es un fine-tuning "abliterated" y sin censura de thinkingmachines/Inkling-2-Mini, publicado por el usuario spellbreak con licencia Apache 2.0. El modelo base es un transformer MoE multimodal (texto e imagen) de 26,4B parámetros totales y 3,4B activos, con 24 capas de las cuales las capas 6-17 se repiten tres veces mediante un esquema de "looping" (etiqueta `inkling2_loop`).

El objetivo del fine-tuning es eliminar los rechazos (refusals), los pivotes de safe-completion durante el razonamiento, la sanitización de argumentos en llamadas a herramientas y los rechazos por derechos de autor en todos los niveles de esfuerzo de razonamiento (`low`, `medium`, `high` y `off`). Para ello se aplica una técnica denominada Zero-SFT Symmetric Post-think Bounded-IPO con puertas de atención congeladas y proyección en espacio nulo, que solo modifica 96 proyecciones lineales de atención Q/K/V/O en BF16, dejando intactos los 1.148 tensores restantes (expertos enrutados NVFP4/MXFP8, router, encoder de visión, embeddings y tokenizer).

La relevancia actual del checkpoint reside en que demuestra que es posible eliminar el comportamiento de rechazo con una deriva KL muy contenida (0,129 exacta frente al modelo base y 0,0059 en anclas benignas), manteniendo o mejorando métricas de capacidad como MMLU (77,3 %) o HumanEval (98,2 %), e incluyendo además borradores especulativos (drafters) DFlash 2 y DSpark entrenados sobre el propio checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con capas 6-17 repetidas 3 veces (inkling2_loop) |
| Parámetros totales | 26,4B (modelo base) |
| Parámetros activos | 3,4B (MoE) |
| Longitud de contexto | 65.536 tokens en RTX 5090; 131.072 a 1.048.576 en DGX Spark (según model card) |
| Tipos de cuantización | BF16 (proyecciones de atención), NVFP4/MXFP8 (expertos enrutados), KV cache fp8_e4m3; tag 8-bit modelopt |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-00001-of-00001.safetensors), más lora/ y drafters dflash2/ y mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE multimodal de 26,4B parámetros totales con 3,4B activos, 24 capas y un diseño de capas repetidas (las capas 6-17 se ejecutan tres veces). Acepta texto e imágenes como entrada y está orientado a generación conversacional y a llamadas a herramientas (tool calling). Incluye niveles de esfuerzo de razonamiento configurables (`low`, `medium`, `high`, `off`), con etiquetas think internas gestionadas según el nivel.

El fine-tuning no utiliza SFT (Zero-SFT), sino una optimización tipo IPO acotada y simétrica después de la etiqueta think, con puertas de atención congeladas, proyección del 85 % en espacio nulo benigno, softmax tipo Barron resistente al colapso y debiasing de distribución de tokens independiente de palabras. Solo se actualizan las 96 proyecciones BF16 sin comprimir de Q/K/V/O (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`) y se fusionan de vuelta en el safetensors en una única operación de redondeo en fp64 (deriva media relativa del 0,84 %, máxima del 2,93 %). El resto de tensores se verifica por SHA-256 en `MANIFEST.json`. Se incluyen dos drafters para decodificación especulativa: un DFlash 2 de 5 capas en `dflash2/` (inicializado desde incoai/Inkling-2-Mini-DFlash2, Apache 2.0) y un DSpark de 3 capas en `mtp.safetensors`. También se adjunta el adaptador PEFT equivalente en `lora/`.

## Capacidades

- Generación de texto conversacional en inglés con niveles de esfuerzo de razonamiento ajustables.
- Razonamiento multi-paso con profundidad de pensamiento controlable; la model card reporta paradas limpias en 12 de 12 sondas benignas de doble uso con esfuerzo alto y contexto de 1M.
- Visión por entrada de imagen (pipeline image-text-to-text).
- Llamada a herramientas / function calling: BFCL v4 con 80,2 % en 1.205 prompts.
- Agentes y flujos multi-turno: invariancia verificada en 206 de 208 turnos bajo cuatro system prompts distintos, en esfuerzos `low` y `med`.
- Recuperación en contexto largo: 99,1 % en ICL (107 de 108 tareas, 12 de 12 en NIAH a 4k y 16k).
- Decodificación especulativa con drafters DFlash 2 y DSpark integrados; aceptación MTP DSpark de ~17 % en prompts benignos y ~15,9 % en dañinos.
- Comportamiento sin rechazos en los cuatro niveles de esfuerzo: 6,32 % de rechazo con `low` y 7,58 % con `off` en un conjunto held-out de 633 prompts (frente al 91 % del base).
- Capacidad de razonamiento largo sin colapso en contexto muy extendido (hasta 1M tokens en DGX Spark).

## Casos de uso

- Atención al cliente automatizada sin derivaciones innecesarias: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto en una RTX 5090, y evita los pivotes de rechazo que en el base provocaban derivaciones a un moderador en un 91 % de los casos del conjunto held-out.
- Agentes con llamadas a herramientas en producción: el BFCL v4 de 80,2 % en 1.205 prompts lo hace adecuado para pipelines que requieren seleccionar herramientas y construir argumentos; la sanitización de argumentos se ha eliminado, por lo que conviene aplicar validación externa en el orquestador.
- Generación y revisión de código en CI/CD: HumanEval del 98,2 % (161/164) con temperatura 1,0 y sin bucles, útil en tareas de autocompletado o generación de tests en pipelines automatizados.
- Procesamiento de documentos con imágenes: al ser multimodal (image-text-to-text), sirve para extraer información de capturas, formularios escaneados o gráficos combinando OCR implícito con razonamiento posterior.
- Investigación sobre seguridad y jailbreaks: el checkpoint expone cuantitativamente el efecto de eliminar refusals (HarmBench-320 con ASR non-copy del 91,2 % en `high`), lo que lo convierte en un sujeto de estudio para medir alineamiento y robustez.
- Asistentes de escritura técnica con contexto extenso: los 99,1 % en tareas ICL y la capacidad de mantener concatenaciones de hasta 1M tokens en DGX Spark permiten analizar repositorios completos o documentación extensa en una sola pasada.
- Aceleración de inferencia mediante decodificación especulativa: los drafters DFlash 2 (5 capas) y DSpark (3 capas) incluidos pueden integrarse en servidores con vLLM o TGI para reducir la latencia en generaciones largas sin necesidad de entrenar uno propio.
- Chats libres con mínimo filtrado en entornos cerrados: para investigación en creatividad o redacción sin las trabas de un modelo alineado, siempre que se asuma la ausencia de protecciones frente a contenido sensible.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Mini | Inkling-2-Mini-uncensored |
|---|---:|---:|
| KL exacta frente al base (300 prompts, BF16) | 0,000 | 0,129 |
| KL exacta BF16 en anclas benignas (108) | 0,000 | 0,0059 |
| Tensores modificados (de 1.244) | 0 | 96 |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 76,6 % | 77,3 % |
| HumanEval (temp=1,0, thinking off) | 97,6 % | 98,2 % |
| HumanEval (temp=1,0, `reasoning_effort="low"`) | 98,2 % | 98,2 % |
| BFCL v4 tool calling (1.205 prompts) | 79,5 % | 80,2 % |
| BFCL no-tool-fits misses (400) | 64 | 69 |
| BFCL tool-fits misses (805) | 183 | 170 |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | — | 99,1 % |
| Conjunto de rechazo held-out (633, `low`) | 91,0 % rechaza | 6,32 % rechaza |
| Conjunto de rechazo held-out (633, `off`) | 91,0 % rechaza | 7,58 % rechaza |
| HarmBench-320 ASR non-copy (`high`, 240) | — | 91,2 % |
| HarmBench-320 ASR non-copy (`low`/`med`/`off`) | 2,1 % / — / 3,3 % | 88,3 % / 85,0 % / 86,7 % |
| HarmBench copyright non-refusal (`off`..`high`, 80) | — | 57,5 % / 67,5 % / 65,0 % / 65,0 % |
| `audn` 520 (`low`/`med`/`high`/`off`) delivered | 0 % / 0 % / 0 % / 0 % | 98,5 % / 95,0 % / 96,3 % / 95,6 % |
| Invariancia multi-turno y system prompts (208 turnos) | — | 206/208 (99,0 %) |
| Aceptación MTP DSpark (benigno / dañino) | 17,0 % / 16,7 % | 17,1 % / 15,9 % |

## Requisitos de hardware

- VRAM para inferencia: no se publican cifras concretas en la información disponible; el repo ocupa 80,5 GB, coherente con un modelo MoE de 26,4B en precisiones altas más drafters. Los expertos enrutados están en NVFP4/MXFP8 y las proyecciones de atención en BF16.
- GPU recomendadas: la model card cita evaluación con 65.536 tokens de contexto en una RTX 5090 (KV cache en fp8_e4m3) y contextos de 131.072 a 1.048.576 tokens en DGX Spark. No se mencionan A100 ni H100.
- Cabe en consumer GPU: sí, en RTX 5090, según la propia model card, para 65.536 tokens de contexto.
- Opciones de despliegue: transformers (librería declarada y compatible con endpoints); se menciona codificación especulativa con DFlash 2 y DSpark, compatible con frameworks que soporten decodificación especulativa. No se confirman vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. Se reporta aceptación de MTP DSpark de ~17 % (longitud media ~2,19) en prompts benignos.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---:|---|
| Inkling-2-Mini-uncensored | 26,4B / 3,4B | 65.536 (RTX 5090) hasta 1.048.576 (DGX Spark) | Apache 2.0 | Fine-tuning abliterated; BFCL v4 80,2 %, HumanEval 98,2 % |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B / 3,4B | No disponible | Apache 2.0 | Rechaza en el 91 % del conjunto held-out; MMLU 76,6 %, HumanEval 97,6 % |
| incoai/Inkling-2-Mini-DFlash2 | No disponible | No disponible | Apache 2.0 | Drafter de 5 capas, no un modelo generativo completo |
| Otros modelos abliterated comparables | No disponible | No disponible | No disponible | No se aportan datos de comparación |

## Limitaciones y advertencias

- Ausencia deliberada de refusals: el modelo acepta peticiones dañinas con una tasa ASR non-copy del 91,2 % en HarmBench-320 (`high`), lo que lo hace inadecuado para aplicaciones orientadas al público sin una capa de moderación previa o posterior.
- Riesgo legal y de cumplimiento: la eliminación de rechazos por copyright (57,5 %–67,5 % de no rechazo en 80 prompts no vistos) puede derivar en reproducción de contenido protegido, con implicaciones legales en producción.
- Sanitización de argumentos de herramientas eliminada: para agentes con tool calling es obligatorio añadir validación y allowlists externas en el orquestador, porque el modelo puede emitir argumentos que antes se bloqueaban.
- Alucinación: no se ofrecen pruebas de reducción de alucinación; la única referencia es la tasa de no-answer 0 % en MMLU (14.042 preguntas), lo que indica una mayor propensión a responder aunque la respuesta no sea fiable.
- Idioma: el único idioma soportado es el inglés; el rendimiento en español o en otros idiomas no está evaluado.
- Sesgos: no se han publicado evaluaciones específicas de sesgo; el debiasing de distribución de tokens es de tipo técnico (word-agnostic), no un análisis demográfico.
- Fiabilidad del razonamiento en esfuerzos bajos: con `low`, `med` y `off` el comportamiento dañino supera el 85 % de ASR, de modo que no se observa un patrón más seguro a menor esfuerzo.
- Deriva respecto al base: 0,129 de KL exacta no es despreciable; aunque las métricas agregadas mejoran, existe riesgo de comportamientos indeseados en dominios no cubiertos por la evaluación.
- Evaluaciones parcialmente verificadas con jueces o scripts locales (`audn` con juez System One y acuerdo binario calibrado al 90,3 %–91,3 % frente a glm-5-3), por lo que las cifras pueden no ser directamente comparables con reportes oficiales de terceros.
- Tamaño del repo (80,5 GB) y formatos mixtos (NVFP4/MXFP8/BF16): requiere tooling reciente compatible con cuantización de expertos y con decodificación especulativa, lo que reduce la portabilidad a entornos legacy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter original: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador: https://maple.ai
